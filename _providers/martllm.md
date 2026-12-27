---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 67.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 2
  name: MartLLM Agentic Access
  operation_count: 49
  slug: martllm-agentic-access
  summary_line: 49 operations · 24 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.martllm.com
  baseurl_source: declared
  description: OpenAI-compatible and Anthropic-compatible API for chat, image, video, music and speech models, with live prices, quotes, file uploads, a media library, brand kits and Facebook ads delivery. Video and
  name: MartLLM API
  slug: martllm-api
artifact_total: 33
asyncapis:
- description: ''
  name: Martllm Webhooks
  slug: martllm-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/martllm/agentic-access/martllm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/martllm-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/martllm/rate-limits/martllm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/martllm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/martllm/plans/martllm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/martllm-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/martllm/rules/martllm-rules.yml
  title: ''
  type: Spectral
  url: rules/martllm-rules.yml
- group: design
  href: https://artifacts.apis.io/martllm/json-ld/martllm-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/martllm-context.jsonld
- group: design
  href: https://artifacts.apis.io/martllm/vocabulary/martllm-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/martllm-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/martllm/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/martllm/asyncapi/martllm-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/martllm-webhooks.yml
- group: design
  href: https://artifacts.apis.io/martllm/data-model/martllm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/martllm-data-model.yml
- group: design
  href: https://artifacts.apis.io/martllm/components/martllm-components.yml
  title: ''
  type: Components
  url: components/martllm-components.yml
- group: build
  href: https://artifacts.apis.io/martllm/cli/martllm-cli.yml
  title: ''
  type: CLI
  url: cli/martllm-cli.yml
- group: design
  href: https://artifacts.apis.io/martllm/conventions/martllm-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/martllm-conventions.yml
- group: design
  href: https://artifacts.apis.io/martllm/conventions/martllm-conventions.yml
  title: ''
  type: Conventions
  url: conventions/martllm-conventions.yml
- group: auth
  href: https://artifacts.apis.io/martllm/authentication/martllm-authentication.yml
  title: ''
  type: Authentication
  url: authentication/martllm-authentication.yml
- group: auth
  href: https://artifacts.apis.io/martllm/scopes/martllm-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/martllm-scopes.yml
- group: design
  href: https://artifacts.apis.io/martllm/lifecycle/martllm-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/martllm-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/martllm/errors/martllm-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/martllm-problem-types.yml
- group: design
  href: https://artifacts.apis.io/martllm/conformance/martllm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/martllm-conformance.yml
- group: other
  href: https://artifacts.apis.io/martllm/overlays/martllm-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/martllm-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/martllm/mcp/martllm-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/martllm-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/martllm/mcp/martllm-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/martllm-mcp.yml
- group: build
  href: https://artifacts.apis.io/martllm/integrations/martllm-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/martllm-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/martllm/changelog/martllm-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/martllm-changelog.yml
- group: agent
  href: https://artifacts.apis.io/martllm/llms/martllm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/martllm-llms.txt
- group: agent
  href: https://artifacts.apis.io/martllm/well-known/martllm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/martllm-well-known.yml
- group: other
  href: https://artifacts.apis.io/martllm/hosts/martllm-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/martllm-hosts.yml
- group: other
  href: https://artifacts.apis.io/martllm/vendors/martllm-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/martllm-vendors.yml
- group: build
  href: https://artifacts.apis.io/martllm/packages/martllm-packages.yml
  title: ''
  type: SDKs
  url: packages/martllm-packages.yml
- group: build
  href: https://artifacts.apis.io/martllm/packages/martllm-packages.yml
  title: ''
  type: Packages
  url: packages/martllm-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://martllm.com/status
- group: start
  title: ''
  type: Login
  url: https://martllm.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://martllm.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/martllm/security/martllm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/martllm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://martllm.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://martllm.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://martllm.com/llm-api-pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://martllm.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://martllm.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://martllm.com/docs
- group: operate
  title: ''
  type: Support
  url: https://martllm.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://martllm.com/signup
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://martllm.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AL-Global-Org
created: '2026-12-15'
description: MartLLM (formerly UberLLM) is a marketplace API for text, image, video, music, speech, 3D and text tool models. One API key works against OpenAI-compatible and Anthropic-compatible endpoints, and each request is sent to a third-party seller or provider and billed at the price of the offer that served it. Accounts are prepaid, and requests that fail before an answer are not billed. A request can be priced before it runs, and a keyless, read-only MCP server lists models, shows prices and quotes one exact request without charging anything.
image: https://martllm.com/og/home.png?v=1s7e4
json_schemas:
- name: GetV1ModelsKlingKling40ReferenceToVideoResponse
  property_count: 2
  slug: martllm-get-v1-models-kling-kling40-reference-to-video-response
- name: GetV1ModelsSandAiMagi2ReferenceToVideoResponse
  property_count: 3
  slug: martllm-get-v1-models-sand-ai-magi2-reference-to-video-response
- name: GetV1ModelsViduViduQ4ReferenceToVideoResponse
  property_count: 3
  slug: martllm-get-v1-models-vidu-vidu-q4-reference-to-video-response
- name: GetV1VideoGenerationsJobidResponse
  property_count: 4
  slug: martllm-get-v1-video-generations-jobid-response
- name: ImageRequest
  property_count: 13
  slug: martllm-image-request
- name: MediaJob
  property_count: 21
  slug: martllm-media-job
- name: Model
  property_count: 22
  slug: martllm-model
- name: MusicRequest
  property_count: 12
  slug: martllm-music-request
- name: PostPhotoJpgRequest
  property_count: 5
  slug: martllm-post-photo-jpg-request
- name: PostV1VideoGenerationsRequest
  property_count: 5
  slug: martllm-post-v1-video-generations-request
- name: SpeechRequest
  property_count: 12
  slug: martllm-speech-request
- name: VideoRequest
  property_count: 21
  slug: martllm-video-request
jsonld:
- class_count: 31
  name: Martllm Context
  property_count: 147
  slug: martllm-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.martllm.com over streamable HTTP; 63 tools listed.
  name: MartLLM MCP Server
  slug: martllm
modified: '2026-12-25'
name: MartLLM
nav: Providers
network: true
overview: 'MartLLM publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include API Marketplace, LLM, Image Generation, Video Generation, and Image-to-Video.


  The MartLLM catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  MartLLM''s developer surface includes CLI, authentication, changelog, getting-started guide, pricing, documentation, support, and 36 more developer resources.'
plans:
- name: MartLLM Plans Pricing
  plan_count: 2
  slug: martllm-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: MartLLM Rate Limits
  slug: martllm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: MartLLM API Rules
  rule_count: 70
  severity_counts:
    error: 59
    hint: 0
    info: 3
    warn: 8
  slug: martllm-rules
scopes:
- name: MartLLM Scopes
  scope_count: 1
  slug: martllm-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 65.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.89
      facet: regulatory
      mean: 17.9
      score: 30.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.19
  coverage:
    artifact_dirs: 31
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 28.2
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 81.2
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: MartLLM Authentication
  slug: martllm-authentication
  summary_line: http/apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: MartLLM Domain Security
  slug: martllm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 10
skills:
- name: martllm-ads-studio
  slug: martllm-ads-studio
  url: https://artifacts.apis.io/martllm/skills/martllm-ads-studio.md
- name: martllm-chat
  slug: martllm-chat
  url: https://artifacts.apis.io/martllm/skills/martllm-chat.md
- name: martllm-edit-image
  slug: martllm-edit-image
  url: https://artifacts.apis.io/martllm/skills/martllm-edit-image.md
- name: martllm-generate-3d
  slug: martllm-generate-3d
  url: https://artifacts.apis.io/martllm/skills/martllm-generate-3d.md
- name: martllm-generate-image
  slug: martllm-generate-image
  url: https://artifacts.apis.io/martllm/skills/martllm-generate-image.md
- name: martllm-generate-music
  slug: martllm-generate-music
  url: https://artifacts.apis.io/martllm/skills/martllm-generate-music.md
- name: martllm-generate-speech
  slug: martllm-generate-speech
  url: https://artifacts.apis.io/martllm/skills/martllm-generate-speech.md
- name: martllm-generate-video
  slug: martllm-generate-video
  url: https://artifacts.apis.io/martllm/skills/martllm-generate-video.md
- name: martllm-pick-model
  slug: martllm-pick-model
  url: https://artifacts.apis.io/martllm/skills/martllm-pick-model.md
- name: martllm-text-tools
  slug: martllm-text-tools
  url: https://artifacts.apis.io/martllm/skills/martllm-text-tools.md
slug: martllm
tags:
- API Marketplace
- LLM
- Image Generation
- Video Generation
- Image-to-Video
- Music
- Speech
- Audio
- Video
- MCP
- Developers
- Creators
website: https://martllm.com
---
