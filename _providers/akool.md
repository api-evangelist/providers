---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Akool Agentic Access
  operation_count: 13
  slug: akool-agentic-access
  summary_line: 13 operations · 8 acting
api_count: 1
apis:
- baseURL: https://openapi.akool.com
  baseurl_source: declared
  description: Mint a Bearer token from a clientId / clientSecret pair.
  name: Akool Authentication API
  slug: akool-authentication-api
- baseURL: https://openapi.akool.com
  baseurl_source: declared
  description: Swap a source face onto a target image or video.
  name: Akool Face Swap API
  slug: akool-face-swap-api
- baseURL: https://openapi.akool.com
  baseurl_source: declared
  description: Text-to-image and image-to-image generation.
  name: Akool Image Generation API
  slug: akool-image-generation-api
- baseURL: https://openapi.akool.com
  baseurl_source: declared
  conformant_ops: 1
  description: Real-time streaming avatar sessions over WebRTC (Agora / LiveKit / TRTC).
  name: Akool Live Avatar API
  slug: akool-live-avatar-api
- baseURL: https://openapi.akool.com
  baseurl_source: declared
  description: Generate a speaking avatar video from text or audio.
  name: Akool Talking Avatar API
  slug: akool-talking-avatar-api
- baseURL: https://openapi.akool.com
  baseurl_source: declared
  description: Animate a still portrait into a talking video.
  name: Akool Talking Photo API
  slug: akool-talking-photo-api
- baseURL: https://openapi.akool.com
  baseurl_source: declared
  conformant_ops: 1
  description: Translate a video into other languages with optional lip-sync.
  name: Akool Video Translation API
  slug: akool-video-translation-api
- baseURL: https://openapi.akool.com
  baseurl_source: declared
  description: The marketplace-run API from Akool, for marketplace-run.
  name: Akool Marketplace Run API
  slug: akool-marketplace-run-api
- baseURL: https://openapi.akool.com
  baseurl_source: declared
  description: The model-hub-client API from Akool, for model-hub-client.
  name: Akool Model Hub Client API
  slug: akool-model-hub-client-api
- baseURL: https://openapi.akool.com
  baseurl_source: declared
  description: The pricing API from Akool, for pricing.
  name: Akool Pricing API
  slug: akool-pricing-api
artifact_total: 44
collections:
- collection_type: open
  name: Akool Open Authentication API
  slug: open-akool-authentication-api
- collection_type: open
  name: Akool Open Authentication Face Swap API
  slug: open-akool-face-swap-api
- collection_type: open
  name: Akool Open Authentication Image Generation API
  slug: open-akool-image-generation-api
- collection_type: open
  name: Akool Open Authentication Live Avatar API
  slug: open-akool-live-avatar-api
- collection_type: open
  name: Akool Open Authentication Talking Avatar API
  slug: open-akool-talking-avatar-api
- collection_type: open
  name: Akool Open Authentication Talking Photo API
  slug: open-akool-talking-photo-api
- collection_type: open
  name: Akool Open Authentication Video Translation API
  slug: open-akool-video-translation-api
- collection_type: open
  name: Akool OpenAPI
  slug: open-akool
common:
- group: operate
  href: https://artifacts.apis.io/akool/changelog/akool-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/akool-changelog.yml
- group: design
  href: https://artifacts.apis.io/akool/rules/akool-rules.yml
  title: ''
  type: Spectral
  url: rules/akool-rules.yml
- group: design
  href: https://artifacts.apis.io/akool/json-ld/akool-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/akool-context.jsonld
- group: design
  href: https://artifacts.apis.io/akool/vocabulary/akool-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/akool-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/akool/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/akool/data-model/akool-data-model.yml
  title: ''
  type: DataModel
  url: data-model/akool-data-model.yml
- group: auth
  href: https://artifacts.apis.io/akool/security/akool-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/akool-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/akool/errors/akool-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/akool-problem-types.yml
- group: design
  href: https://artifacts.apis.io/akool/conformance/akool-conformance.yml
  title: ''
  type: Conformance
  url: conformance/akool-conformance.yml
- group: other
  href: https://artifacts.apis.io/akool/overlays/akool-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/akool-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/akool/llms/akool-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/akool-llms.txt
- group: other
  href: https://artifacts.apis.io/akool/a2a/akool-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/akool-a2a.yml
- group: agent
  href: https://artifacts.apis.io/akool/mcp/akool-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/akool-mcp.yml
- group: auth
  href: https://artifacts.apis.io/akool/well-known/akool-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/akool-security.txt
- group: agent
  href: https://artifacts.apis.io/akool/well-known/akool-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/akool-well-known.yml
- group: other
  href: https://artifacts.apis.io/akool/hosts/akool-hosts.yml
  title: ''
  type: Hosts
  url: hosts/akool-hosts.yml
- group: build
  href: https://artifacts.apis.io/akool/integrations/akool-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/akool-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/akool/vendors/akool-vendors.yml
  title: ''
  type: Vendors
  url: vendors/akool-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://akool.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.akool.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://akool.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://akool.com/pricing
- group: start
  title: ''
  type: Login
  url: https://akool.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.akool.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.akool.com/sdk/jssdk-start
- group: docs
  title: ''
  type: APIReference
  url: https://docs.akool.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/akool/security/akool-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/akool-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/akool/security/akool-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/akool-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/akool/agentic-access/akool-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/akool-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/akool/authentication/akool-authentication.yml
  title: ''
  type: Authentication
  url: authentication/akool-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AKOOL-Official
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/akoolai
- group: company
  title: ''
  type: Website
  url: https://akool.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.akool.com
- group: commercial
  href: https://artifacts.apis.io/akool/plans/akool-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/akool-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/akool/rate-limits/akool-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/akool-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/akool/finops/akool-finops.yml
  title: ''
  type: FinOps
  url: finops/akool-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://akool.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/akool-official/skills
coverage:
  checked: '2026-12-06'
  detail: Documentation is rendered via Mintlify JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.akool.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-11'
description: Akool is a generative AI platform for video and imagery - talking avatars, talking photos, face swap, video translation with lip-sync, background change, image generation, and a real-time streaming (live) avatar product. The Akool OpenAPI exposes these tools as an HTTPS REST API under https://openapi.akool.com, authenticated with a Bearer token minted from a clientId / clientSecret pair (or a direct x-api-key). Generation is asynchronous - callers create a task, then poll by id or receive an encrypted webhook callback when the task completes. The Live Avatar product opens a real-time session whose media is carried over a third-party WebRTC transport (Agora, LiveKit, or TRTC).
finops:
- has_sources: true
  method: generated
  name: Akool Finops
  primary_unit: ''
  service_category: AI and Machine Learning
  slug: akool-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/akool.png
json_schemas:
- name: ApiModelDetail
  property_count: 17
  slug: akool-api-model-detail
- name: ApiModelListResponse
  property_count: 2
  slug: akool-api-model-list-response
- name: ClientCapabilities
  property_count: 8
  slug: akool-client-capabilities
- name: CustomerTaskListResponse
  property_count: 2
  slug: akool-customer-task-list-response
- name: DocumentResponse
  property_count: 7
  slug: akool-document-response
- name: ModelRunRequest
  property_count: 3
  slug: akool-model-run-request
- name: ModelRunResponse
  property_count: 5
  slug: akool-model-run-response
- name: PricePreviewRequest
  property_count: 3
  slug: akool-price-preview-request
- name: PricePreviewResponse
  property_count: 6
  slug: akool-price-preview-response
- name: PublicModelPricingResponse
  property_count: 6
  slug: akool-public-model-pricing-response
- name: TalkingAvatarRequest
  property_count: 7
  slug: akool-talking-avatar-request
- name: TalkingPhotoRequest
  property_count: 5
  slug: akool-talking-photo-request
- name: TaskStatusResponse
  property_count: 11
  slug: akool-task-status-response
- name: VideoTask
  property_count: 4
  slug: akool-video-task
- name: VideoTranslateRequest
  property_count: 8
  slug: akool-video-translate-request
jsonld:
- class_count: 26
  name: Akool Context
  property_count: 109
  slug: akool-context
layout: provider
mcp_servers:
- description: Remote MCP server at openapi.akool.com over HTTP; 25 tools listed.
  name: Akool MCP Server
  slug: akool
modified: '2026-07-11'
name: Akool
nav: Providers
network: true
overview: 'Akool publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Authentication API, Face Swap API, Image Generation API, and 7 more. Tagged areas include AI Avatars, Video Generation, AI Video, Face Swap, and Generative AI.


  The Akool catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Akool''s developer surface includes changelog, support, pricing, getting-started guide, API reference, authentication, documentation, and 32 more developer resources.'
plans:
- name: Akool Plans Pricing
  plan_count: 5
  slug: akool-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 4
  name: Akool Rate Limits
  slug: akool-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Akool API Rules
  rule_count: 53
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 6
  slug: akool-rules
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.34
      facet: regulatory
      mean: 17.9
      score: 26.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.16
  coverage:
    artifact_dirs: 33
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 41.7
    developer_ergonomics: 54.0
    discoverability: 85.0
    operational_transparency: 35.7
  previous_composite: 46.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 72.7
      derived: 8
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 26.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/akool/akool-2026-07-25T195517.png
security:
- kind: authentication
  name: Akool Authentication
  slug: akool-authentication
  summary_line: http/apiKey · 2 schemes
- kind: domain-security
  name: Akool Domain Security
  slug: akool-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Akool Vulnerability Disclosure
  slug: akool-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: image-generate
  slug: akool-image-generate
  url: https://artifacts.apis.io/akool/skills/akool-image-generate.md
slug: akool
tags:
- AI Avatars
- Video Generation
- AI Video
- Face Swap
- Generative AI
- Talking Avatar
- Video Translation
- Live Avatar
website: https://akool.com
---
